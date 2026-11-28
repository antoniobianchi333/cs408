#!/usr/bin/env python3
"""Reconcile Batch 1 native WIP slides with the expanded candidate order.

Input JSON is a compact, notes-free readback built from the full native
`get_presentation` response. Recursively collect text from
`slides[].pageElements[]` and every `elementGroup.children[]`, and set
`readback_mode` to `native_page_elements_recursive` and
`includes_group_child_text` to true. Also collect every native `pageElements`
object ID, including recursive group children, into each slide's `element_ids`.
The text-only Slides readback can omit grouped text, and text alone cannot
distinguish builds whose visible words are identical. The script aligns the
whole WIP sequence against every candidate row using both text and object IDs.
Existing correspondence is only a small tie preference; it does not constrain
source page labels. The script rewrites the correspondence and insertion-gap
CSVs after validating that the WIP is a unique, ordered subsequence of the
complete candidate map. Optional visual overrides pin slides whose image
pixels change while their native element IDs and extracted text remain
unchanged; these overrides must record the exact source-page comparison.

Use the connected Google Slides full-presentation readback to prepare the
JSON. Do not add speaker notes to the input; notes are unrelated to slide
correspondence.
"""

from __future__ import annotations

import argparse
import csv
import json
import posixpath
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


CORRESPONDENCE_FIELDS = [
    "wip_slide_number", "wip_slide_object_id", "candidate_output_slide",
    "row_type", "source_filename", "source_pdf_page", "source_build_state",
    "alignment_score", "object_alignment_score", "alignment_basis",
]
GAP_FIELDS = [
    "candidate_output_slide", "row_type", "source_filename",
    "source_pdf_page", "source_build_state", "source_build_chunk_ids",
    "wip_insert_after_slide", "wip_insert_before_slide",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def tokens(value: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", value).casefold()
    return re.findall(r"\w+", normalized, flags=re.UNICODE)


def similarity(left: str, right: str) -> float:
    a, b = tokens(left), tokens(right)
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


def candidate_slide_texts(path: Path) -> dict[int, str]:
    """Read candidate text in presentation order, resolving slide relationships."""
    ns = {
        "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
        "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
    }
    result: dict[int, str] = {}
    with ZipFile(path) as package:
        presentation = etree.fromstring(package.read("ppt/presentation.xml"))
        rels = etree.fromstring(package.read("ppt/_rels/presentation.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels.findall("rel:Relationship", ns)}
        nodes = presentation.findall("p:sldIdLst/p:sldId", ns)
        for number, node in enumerate(nodes, 1):
            target = targets[node.get(f"{{{ns['r']}}}id")]
            part = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("ppt", target))
            root = etree.fromstring(package.read(part))
            result[number] = "\n".join(root.xpath(".//a:t/text()", namespaces=ns))
    return result


def candidate_slide_object_ids(path: Path) -> dict[int, set[str]]:
    """Read each candidate slide's DrawingML shape/object IDs in order."""
    ns = {
        "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
    }
    result: dict[int, set[str]] = {}
    with ZipFile(path) as package:
        presentation = etree.fromstring(package.read("ppt/presentation.xml"))
        rels = etree.fromstring(package.read("ppt/_rels/presentation.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels.findall("rel:Relationship", ns)}
        nodes = presentation.findall("p:sldIdLst/p:sldId", ns)
        for number, node in enumerate(nodes, 1):
            target = targets[node.get(f"{{{ns['r']}}}id")]
            part = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("ppt", target))
            root = etree.fromstring(package.read(part))
            object_ids = set()
            for node in root.xpath(".//p:cNvPr", namespaces=ns):
                parent = node.getparent()
                if (
                    parent is not None
                    and etree.QName(parent).localname == "nvGrpSpPr"
                    and parent.getparent() is not None
                    and etree.QName(parent.getparent()).localname == "spTree"
                ):
                    continue
                object_ids.add(node.get("id"))
            result[number] = object_ids
    return result


def object_similarity(left: list[str], right: set[str]) -> float:
    a, b = set(map(str, left)), set(map(str, right))
    union = a | b
    return len(a & b) / len(union) if union else 0.0


def ordered_assignment(
    wip_rows: list[dict[str, str]], candidate_rows: list[dict[str, str]],
    current_by_wip: dict[int, int], candidate_text: dict[int, str],
    candidate_objects: dict[int, set[str]],
    forced_by_wip_object_id: dict[str, int],
) -> tuple[list[tuple[int, float]], list[list[float]]]:
    """Choose an ordered subsequence using text and native object-ID evidence."""
    n, m = len(wip_rows), len(candidate_rows)
    if n > m:
        raise ValueError(f"{n} WIP slides cannot map to {m} candidate rows")
    score = []
    for w in wip_rows:
        row_scores = []
        for c in candidate_rows:
            output = int(c["output_slide"])
            forced = forced_by_wip_object_id.get(w.get("slide_object_id", ""))
            if forced is not None and output != forced:
                row_scores.append(float("-inf"))
                continue
            text_score = similarity(w.get("text", ""), candidate_text.get(output, ""))
            object_score = object_similarity(w.get("element_ids", []), candidate_objects.get(output, set()))
            # Text carries the content match; object IDs break ties between
            # visually distinct builds whose visible words are identical.
            row_scores.append(text_score + 0.02 * object_score)
        score.append(row_scores)
    # Preserve previous decisions only as a final tie preference.
    bonus = [
        [0.00001 if current_by_wip.get(int(w["slide_number"])) == int(c["output_slide"]) else 0.0
         for c in candidate_rows]
        for w in wip_rows
    ]
    dp = [[float("-inf")] * (m + 1) for _ in range(n + 1)]
    take = [[False] * (m + 1) for _ in range(n + 1)]
    for j in range(m + 1):
        dp[0][j] = 0.0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            skip = dp[i][j - 1]
            match = dp[i - 1][j - 1] + score[i - 1][j - 1] + bonus[i - 1][j - 1]
            if match >= skip:
                dp[i][j] = match
                take[i][j] = True
            else:
                dp[i][j] = skip
    if dp[n][m] == float("-inf"):
        raise ValueError("Could not construct an ordered correspondence")
    chosen: list[tuple[int, float]] = []
    i, j = n, m
    while i:
        if j == 0:
            raise ValueError("Could not backtrack an ordered correspondence")
        if take[i][j]:
            chosen.append((j - 1, score[i - 1][j - 1]))
            i -= 1
            j -= 1
        else:
            j -= 1
    chosen.reverse()
    return chosen, score


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wip-text", required=True, type=Path)
    parser.add_argument("--candidate-pptx", required=True, type=Path)
    parser.add_argument("--candidate-map", required=True, type=Path)
    parser.add_argument("--correspondence", required=True, type=Path)
    parser.add_argument("--gaps", required=True, type=Path)
    parser.add_argument("--overrides", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    payload = json.loads(args.wip_text.read_text(encoding="utf-8"))
    if payload.get("readback_mode") != "native_page_elements_recursive":
        raise ValueError(
            "WIP text must come from get_presentation pageElements with a "
            "recursive read of elementGroup.children"
        )
    if payload.get("includes_group_child_text") is not True:
        raise ValueError("WIP text readback must include text from grouped child objects")
    wip = payload["slides"]
    if any(not isinstance(row.get("element_ids"), list) for row in wip):
        raise ValueError("WIP readback must include native element_ids for every slide")
    candidate = read_csv(args.candidate_map)
    old_correspondence = read_csv(args.correspondence)
    override_rows = []
    if args.overrides:
        override_payload = json.loads(args.overrides.read_text(encoding="utf-8"))
        override_rows = override_payload.get("overrides", [])
    candidate_text = candidate_slide_texts(args.candidate_pptx)
    candidate_objects = candidate_slide_object_ids(args.candidate_pptx)
    current_by_wip = {
        int(row["wip_slide_number"]): int(row["candidate_output_slide"])
        for row in old_correspondence
    }
    if len(wip) != len(old_correspondence):
        raise ValueError("WIP text readback and existing correspondence have different slide counts")
    if sorted(int(row["slide_number"]) for row in wip) != list(range(1, len(wip) + 1)):
        raise ValueError("WIP text readback must be in consecutive native slide order")

    wip_ids = {row["slide_object_id"] for row in wip}
    candidate_ids = {int(row["output_slide"]) for row in candidate}
    forced_by_wip_object_id: dict[str, int] = {}
    for override in override_rows:
        slide_object_id = str(override.get("wip_slide_object_id", ""))
        output = int(override["candidate_output_slide"])
        if slide_object_id not in wip_ids:
            raise ValueError(f"override references unknown WIP slide object {slide_object_id!r}")
        if output not in candidate_ids:
            raise ValueError(f"override references unknown candidate output {output}")
        if not override.get("evidence"):
            raise ValueError(f"override for {slide_object_id} must record its visual evidence")
        if slide_object_id in forced_by_wip_object_id:
            raise ValueError(f"duplicate visual override for WIP object {slide_object_id}")
        forced_by_wip_object_id[slide_object_id] = output

    # Align the whole presentation. A same-source-page constraint can preserve
    # a previous mapping error: text on an adjacent page may have been mistaken
    # for another build state, and image-only pages have no text signal. The
    # existing map is only a small tie-break preference when candidate text is
    # otherwise equally good.
    chosen, scores = ordered_assignment(
        wip, candidate, current_by_wip, candidate_text, candidate_objects,
        forced_by_wip_object_id,
    )
    old_by_wip = {int(row["wip_slide_number"]): row for row in old_correspondence}
    revised: list[dict[str, str]] = []
    changed: list[dict[str, object]] = []
    for local_index, (row, (option_index, picked_score)) in enumerate(zip(wip, chosen, strict=True)):
        number = int(row["slide_number"])
        old = old_by_wip[number]
        picked = candidate[option_index]
        current = current_by_wip[number]
        picked_id = int(picked["output_slide"])
        current_index = next(
            (i for i, item in enumerate(candidate) if int(item["output_slide"]) == current), None
        )
        current_output = current
        current_text_score = similarity(row.get("text", ""), candidate_text.get(current_output, ""))
        current_object_score = object_similarity(
            row.get("element_ids", []), candidate_objects.get(current_output, set())
        )
        picked_text_score = similarity(row.get("text", ""), candidate_text.get(picked_id, ""))
        picked_object_score = object_similarity(
            row.get("element_ids", []), candidate_objects.get(picked_id, set())
        )
        result = {
            "wip_slide_number": str(number),
            "wip_slide_object_id": row["slide_object_id"],
            "candidate_output_slide": str(picked_id),
            "row_type": picked["row_type"],
            "source_filename": picked["source_filename"],
            "source_pdf_page": picked.get("source_pdf_page", ""),
            "source_build_state": picked.get("source_build_state", ""),
            "alignment_score": f"{picked_text_score:.3f}",
            "object_alignment_score": f"{picked_object_score:.3f}",
            "alignment_basis": (
                "manual_visual_source_match" if row["slide_object_id"] in forced_by_wip_object_id
                else "native_object_ids_ordered" if not tokens(row.get("text", ""))
                else "native_full_deck_text_and_object_ids"
            ),
        }
        revised.append(result)
        if current != picked_id:
            def excerpt(value: str) -> str:
                return " ".join(value.split())[:180]

            changed.append({
                "wip_slide": number,
                "old_source_page": old.get("source_pdf_page", ""),
                "new_source_page": result["source_pdf_page"],
                "old_candidate": current,
                "old_score": round(current_text_score, 3),
                "old_object_score": round(current_object_score, 3),
                "new_candidate": picked_id,
                "new_score": round(picked_text_score, 3),
                "new_object_score": round(picked_object_score, 3),
                "new_state": result["source_build_state"],
                "wip_excerpt": excerpt(row.get("text", "")),
                "old_candidate_excerpt": excerpt(candidate_text.get(current, "")),
                "new_candidate_excerpt": excerpt(candidate_text.get(picked_id, "")),
            })

    ordered = revised
    candidate_numbers = [int(row["candidate_output_slide"]) for row in ordered]
    if len(set(candidate_numbers)) != len(candidate_numbers):
        raise ValueError("Correspondence reuses candidate output rows")
    if candidate_numbers != sorted(candidate_numbers):
        raise ValueError("Correspondence does not follow candidate output order")
    candidate_numbers_all = [int(row["output_slide"]) for row in candidate]
    mapped_set = set(candidate_numbers)
    unmapped = [row for row in candidate if int(row["output_slide"]) not in mapped_set]

    gap_rows: list[dict[str, str]] = []
    for row in unmapped:
        number = int(row["output_slide"])
        previous = next((item for item in reversed(ordered)
                         if int(item["candidate_output_slide"]) < number), None)
        following = next((item for item in ordered
                          if int(item["candidate_output_slide"]) > number), None)
        gap_rows.append({
            "candidate_output_slide": str(number),
            "row_type": row["row_type"],
            "source_filename": row["source_filename"],
            "source_pdf_page": row.get("source_pdf_page", ""),
            "source_build_state": row.get("source_build_state", ""),
            "source_build_chunk_ids": row.get("source_build_chunk_ids", ""),
            "wip_insert_after_slide": str(previous["wip_slide_number"]) if previous else "0",
            "wip_insert_before_slide": str(following["wip_slide_number"]) if following else "",
        })
    if len(mapped_set) + len(unmapped) != len(candidate_numbers_all):
        raise ValueError("Candidate coverage is incomplete")

    if args.write:
        write_csv(args.correspondence, CORRESPONDENCE_FIELDS, ordered)
        write_csv(args.gaps, GAP_FIELDS, gap_rows)
    print(json.dumps({
        "revisionId": payload.get("revisionId"),
        "wipSlides": len(ordered), "candidateRows": len(candidate),
        "mappedRows": len(mapped_set), "gapRows": len(gap_rows),
        "gapAnchors": len({(r["wip_insert_after_slide"], r["wip_insert_before_slide"]) for r in gap_rows}),
        "visualOverrides": len(forced_by_wip_object_id),
        "changedMappings": changed,
        "wipCandidateOrderValid": True,
        "candidateCoverageValid": True,
        "written": args.write,
    }, indent=2))


if __name__ == "__main__":
    main()
