#!/usr/bin/env python3
"""Expand Batch 5 Active Clause Coverage source order 13 into its two builds.

Keynote source PDF page 12 / Keynote order 13 has two All-at-Once chunks:
1) apple:appear for the editable Table 1H truth table, then
2) automatic apple:bc-pop for the formal-definition banner.
The existing p79 is the complete final frame. This generator creates cumulative
states before it: no table/banner, then table without banner. The existing p79
remains final (table and banner). All page elements remain editable.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p79"
REQUIRED_REVISION = "8OmCITQOBE7Zvw"
CLONES = ("b5p79s1", "b5p79s2")
CURRENT_OUTPUT = 87
ELEMENT_IDS = tuple(f"p79_i{i}" for i in range(4623, 4741))

# Editable native import groups for Keynote drawable 4128392, the formal
# definition banner. The blue rectangle is 4638/4639; the styled text is split
# across 4641–4648 and 4660. 4640 is the separate example-condition bullet.
BANNER = {"p79_i4638", "p79_i4639", *(f"p79_i{i}" for i in range(4641, 4649)), "p79_i4660"}
# Keynote drawable 4449789 resolves to Table 1H at the table's source bounds.
# Imported editable table content comprises highlight/selection objects 4649–
# 4659 and headers, cells, and grid 4661–4740.
TABLE = {*(f"p79_i{i}" for i in range(4649, 4660)), *(f"p79_i{i}" for i in range(4661, 4741))}
assert len(ELEMENT_IDS) == 118
assert len(BANNER) == 11
assert len(TABLE) == 91
assert BANNER.isdisjoint(TABLE)
assert BANNER | TABLE <= set(ELEMENT_IDS)


def clone_id(clone: str, element: str) -> str:
    return f"{clone}_{element.removeprefix(SOURCE + '_')}"

requests: list[dict] = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({element: clone_id(clone, element) for element in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# State 1 is before the table appears. State 2 has the table but precedes the
# automatically appearing formal-definition banner. The original is state 3.
for element in sorted(BANNER | TABLE):
    requests.append({"deleteObject": {"objectId": clone_id(CLONES[0], element)}})
for element in sorted(BANNER):
    requests.append({"deleteObject": {"objectId": clone_id(CLONES[1], element)}})
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {
        "slideObjectIds": [clone],
        "insertionIndex": CURRENT_OUTPUT - 1 + offset,
    }})

payload = {
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "source_slide": SOURCE,
    "source_output_before_edit": CURRENT_OUTPUT,
    "clones": list(CLONES),
    "states": [
        {"slide": CLONES[0], "state": "0/2", "visible": "page text without animated table and formal definition"},
        {"slide": CLONES[1], "state": "1/2", "visible": "animated truth table; automatic banner not yet visible"},
        {"slide": SOURCE, "state": "2/2", "visible": "truth table and formal-definition banner"},
    ],
    "banner_element_ids": sorted(BANNER),
    "table_element_ids": sorted(TABLE),
    "requests": requests,
}
OUT = ROOT / "out/.build/wip-batch-05/round44-active-clauses-page12/slide-update-requests.json"
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(json.dumps({"required_revision_id": REQUIRED_REVISION,
                  "clone_ids": list(CLONES), "state_count": len(payload["states"]),
                  "request_count": len(requests), "request_file": str(OUT)}, separators=(",", ":")))
