#!/usr/bin/env python3
"""Emit Google Slides API requests for the seven recap reveal states.

Keynote order 54 / Active Logic Coverage source PDF page 49 has seven
cumulative By Paragraph chunks. Keep the final native slide and add six
editable copies before it, deleting only unrevealed paragraph objects per
state. The connected Google Slides API performs the write.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p116"
REVISION = "npfKnPNbCkcHPg"
CLONES = tuple(f"b5p116s{i}" for i in range(1, 7))
ELEMENTS = tuple(f"p116_i{i}" for i in range(6701, 6743))

# Static title/background, followed by the seven source paragraph chunks.
STATIC = {"p116_i6701", "p116_i6702", "p116_i6703", "p116_i6704"}
CHUNKS = (
    {"p116_i6705", "p116_i6706", "p116_i6740"},
    {"p116_i6707", "p116_i6708", "p116_i6709", "p116_i6710"},
    {"p116_i6711", "p116_i6712", "p116_i6713", "p116_i6714",
     "p116_i6715", "p116_i6716", "p116_i6717"},
    {"p116_i6718", "p116_i6719", "p116_i6720", "p116_i6721",
     "p116_i6722", "p116_i6723", "p116_i6724", "p116_i6725",
     "p116_i6726", "p116_i6727", "p116_i6728"},
    {"p116_i6729", "p116_i6730", "p116_i6731", "p116_i6732",
     "p116_i6733", "p116_i6734", "p116_i6735", "p116_i6736"},
    {"p116_i6737", "p116_i6738", "p116_i6741"},
    {"p116_i6739", "p116_i6742"},
)

assert len(ELEMENTS) == 42 and len(set().union(*CHUNKS)) == 38
assert STATIC.isdisjoint(set().union(*CHUNKS))
assert STATIC | set().union(*CHUNKS) == set(ELEMENTS)

def clone_id(clone: str, element: str) -> str:
    return f"{clone}_{element.removeprefix(SOURCE + '_')}"

requests: list[dict] = []
for clone in CLONES:
    mapping = {SOURCE: clone}
    mapping.update({element: clone_id(clone, element) for element in ELEMENTS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": mapping}})

for state, clone in enumerate(CLONES, start=1):
    visible = STATIC | set().union(*CHUNKS[:state])
    for element in ELEMENTS:
        if element not in visible:
            requests.append({"deleteObject": {"objectId": clone_id(clone, element)}})

# The original p116 is output 239 / zero-based index 238.
requests.extend({"updateSlidesPosition": {
    "slideObjectIds": [clone], "insertionIndex": 238 + offset,
}} for offset, clone in enumerate(CLONES))

payload = {
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REVISION,
    "source_slide": SOURCE,
    "states": [{"slide": clone, "visible_chunks": state,
                "summary": ["Today", "definition", "clause assignments",
                            "paired tests", "criterion relationships",
                            "Next Time", "Spring Break"][state - 1]}
               for state, clone in enumerate(CLONES, start=1)]
              + [{"slide": SOURCE, "visible_chunks": 7,
                  "summary": "final source state"}],
    "requests": requests,
}
print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
