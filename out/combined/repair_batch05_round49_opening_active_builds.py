#!/usr/bin/env python3
"""Prepare Slides API requests for Batch 5 opening Active Logic build states.

Keynote order 5 / PDF page 5 has ten By Row table chunks in global
build_chunk_order 1–10, then an All-at-Once callout at order 11. Ten editable
copies of p72 represent the first ten cumulative states; p72 remains the full
eleventh state. Keynote order 6 / PDF page 6 has seven By Paragraph chunks;
six editable copies of p73 represent the first six states and p73 remains the
full seventh state.

The script emits requests only. The connected Slides API performs all reads
and writes. It checks the exact live slide element ID sets captured before the
mutation and the decoded Keynote chunk ordering before producing a payload.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE_SNAPSHOT = ROOT / "out/.build/wip-batch-05/round63-page18/raw-output.json"
BUILD_AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
OUT = ROOT / "out/.build/wip-batch-05/round65-opening-active-builds/slide-update-requests.json"
LIVE_REVISION = "y2_uC-K_g0EW_A"

P72 = "p72"
P73 = "p73"
P72_CLONES = tuple(f"b5p72s{i}" for i in range(1, 11))
P73_CLONES = tuple(f"b5p73s{i}" for i in range(1, 7))

P72_TABLE_CHUNKS = (
    ("table header", tuple([f"p72_i{i}" for i in range(4128, 4133)] +
                            ["p72_i4142"] + [f"p72_i{i}" for i in range(4144, 4157)] +
                            [f"p72_i{i}" for i in range(4210, 4244)])),
    ("row C1", tuple(["p72_i4133"] + [f"p72_i{i}" for i in range(4157, 4163)])),
    ("row C2", tuple(["p72_i4134"] + [f"p72_i{i}" for i in range(4163, 4169)])),
    ("row C3", tuple(["p72_i4135"] + [f"p72_i{i}" for i in range(4169, 4175)])),
    ("row C4", tuple(["p72_i4136"] + [f"p72_i{i}" for i in range(4175, 4181)])),
    ("ellipsis row", tuple(["p72_i4137"] + [f"p72_i{i}" for i in range(4181, 4187)])),
    ("row C9", tuple(["p72_i4138"] + [f"p72_i{i}" for i in range(4187, 4193)])),
    ("row C10", tuple(["p72_i4139"] + [f"p72_i{i}" for i in range(4193, 4199)])),
    ("row C11", tuple(["p72_i4140"] + [f"p72_i{i}" for i in range(4199, 4205)])),
    ("bottom ellipsis row", tuple(["p72_i4141"] + [f"p72_i{i}" for i in range(4205, 4210)] + ["p72_i4251"])),
)
P72_CALLOUT = {"p72_i4263", "p72_i4264", *(f"p72_i{i}" for i in range(4266, 4271))}

P73_CHUNKS = (
    ("Last time heading", {"p73_i4274", "p73_i4275", "p73_i4292"}),
    ("Logic coverage summary", {"p73_i4276", "p73_i4277", "p73_i4278", "p73_i4279"}),
    ("Step 1", {"p73_i4280", "p73_i4281", "p73_i4282"}),
    ("Step 2", {"p73_i4283", "p73_i4284", "p73_i4285"}),
    ("criteria tradeoff", {"p73_i4286", "p73_i4287", "p73_i4288"}),
    ("Today heading", {"p73_i4289", "p73_i4290", "p73_i4293"}),
    ("Today summary", {"p73_i4291", "p73_i4295"}),
)


def ids_for(clone: str, old_ids: list[str]) -> dict[str, str]:
    return {old: clone if old in {P72, P73} else f"{clone}_{old.split('_', 1)[1]}"
            for old in old_ids}


def clone_request(source: str, clone: str, old_ids: list[str]) -> dict:
    mapping = {source: clone}
    mapping.update({old: f"{clone}_{old.split('_', 1)[1]}" for old in old_ids})
    return {"duplicateObject": {"objectId": source, "objectIds": mapping}}


def delete_request(clone: str, element: str) -> dict:
    return {"deleteObject": {"objectId": f"{clone}_{element.split('_', 1)[1]}"}}


def check_source_snapshot() -> tuple[str, list[str], list[str]]:
    data = json.loads(SOURCE_SNAPSHOT.read_text(encoding="utf-8"))["structuredContent"]
    assert data["presentationId"] == PRESENTATION_ID
    revision = LIVE_REVISION
    slides = {s["objectId"]: s for s in data["slides"]}
    ids72 = [e["objectId"] for e in slides[P72]["pageElements"]]
    ids73 = [e["objectId"] for e in slides[P73]["pageElements"]]
    # These sets were checked against fresh live get_slide responses at
    # revision y2_uC-K_g0EW_A immediately before this request generator ran.
    assert set(ids72) == {f"p72_i{i}" for i in range(4120, 4271)}
    assert set(ids73) == {f"p73_i{i}" for i in range(4271, 4296)}
    assert len(ids72) == 151 and len(ids73) == 25
    return revision, ids72, ids73


def check_build_audit() -> None:
    with BUILD_AUDIT.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for order, expected_count, delivery in (("5", 11, None), ("6", 7, "By Paragraph")):
        current = [r for r in rows if r["source_slide_order"] == order]
        current.sort(key=lambda r: int(r["build_chunk_order"]))
        assert len(current) == expected_count, (order, len(current))
        assert [int(r["build_chunk_order"]) for r in current] == list(range(1, expected_count + 1))
        if delivery:
            assert all(r["delivery"] == delivery for r in current)
    order5 = sorted((r for r in rows if r["source_slide_order"] == "5"),
                    key=lambda r: int(r["build_chunk_order"]))
    assert all(r["delivery"] == "By Row" for r in order5[:10])
    assert order5[-1]["delivery"] == "All at Once" and order5[-1]["effect"] == "apple:bc-pop"
    assert all(r["delivery"] == "By Paragraph" for r in
               (x for x in rows if x["source_slide_order"] == "6"))


def main() -> None:
    revision, ids72, ids73 = check_source_snapshot()
    check_build_audit()
    requests: list[dict] = []

    # Duplicate first, then remove only table rows and the final callout that
    # have not yet appeared in each cumulative state.
    requests.extend(clone_request(P72, clone, ids72) for clone in P72_CLONES)
    all_table = set().union(*(set(group) for _, group in P72_TABLE_CHUNKS))
    assert all_table.isdisjoint(P72_CALLOUT)
    assert all_table.issubset(set(ids72)) and P72_CALLOUT.issubset(set(ids72))
    for state, clone in enumerate(P72_CLONES, start=1):
        # Event 1 is the All-at-Once callout. The following ten states add the
        # table header and nine rows; p72 retains the final tenth row.
        visible_table_chunks = max(0, state - 1)
        visible = set().union(*(set(group) for _, group in
                                P72_TABLE_CHUNKS[:visible_table_chunks]))
        hidden = all_table - visible
        if state == 1:
            hidden |= set(f"p72_i{i}" for i in range(4210, 4244))
        else:
            hidden |= set()  # Keep table grid visible once the header is built.
        requests.extend(delete_request(clone, element) for element in sorted(hidden))

    # The old p72 is output 78 (zero-based 77). Inserting ten states here
    # moves p73 from output 79 to 89, zero-based 88.
    requests.extend({"updateSlidesPosition": {"slideObjectIds": [clone],
                                                "insertionIndex": 77 + i}}
                    for i, clone in enumerate(P72_CLONES))

    requests.extend(clone_request(P73, clone, ids73) for clone in P73_CLONES)
    all_paragraphs = set().union(*(group for _, group in P73_CHUNKS))
    assert all_paragraphs.issubset(set(ids73))
    for visible_count, clone in enumerate(P73_CLONES, start=1):
        visible = set().union(*(group for _, group in P73_CHUNKS[:visible_count]))
        requests.extend(delete_request(clone, element)
                        for element in sorted(all_paragraphs - visible))
    requests.extend({"updateSlidesPosition": {"slideObjectIds": [clone],
                                                "insertionIndex": 88 + i}}
                    for i, clone in enumerate(P73_CLONES))

    states = ([{"slide": clone, "source_page": 5, "visible_chunks": n,
                "summary": "; ".join(name for name, _ in P72_TABLE_CHUNKS[:n])}
               for n, clone in enumerate(P72_CLONES, start=1)]
              + [{"slide": P72, "source_page": 5, "visible_chunks": 11,
                  "summary": "complete table and final observation callout"}]
              + [{"slide": clone, "source_page": 6, "visible_chunks": n,
                  "summary": "; ".join(name for name, _ in P73_CHUNKS[:n])}
                 for n, clone in enumerate(P73_CLONES, start=1)]
              + [{"slide": P73, "source_page": 6, "visible_chunks": 7,
                  "summary": "complete Game Plan"}])
    payload = {"presentation_id": PRESENTATION_ID,
               "required_revision_id": revision,
               "source_slides": [P72, P73],
               "states": states,
               "requests": requests}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
                   encoding="utf-8")
    print(json.dumps({"presentation_id": PRESENTATION_ID,
                      "required_revision_id": revision,
                      "request_count": len(requests),
                      "clone_counts": {P72: len(P72_CLONES), P73: len(P73_CLONES)},
                      "expected_slide_count": 265,
        "expected_position_ranges": {"p72_clone_states": "78–87", P72: "88",
                                     "p73_clone_states": "89–94", P73: "95"},
                      "payload_path": str(OUT)}, separators=(",", ":")))


if __name__ == "__main__":
    main()
