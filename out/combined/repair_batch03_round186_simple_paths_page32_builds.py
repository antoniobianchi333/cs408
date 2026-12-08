#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 186.

Fall structural-coverage page 32 / Keynote order 36 has six By Paragraph
chunks in one text drawable. The converted native text is split into six
editable paragraph groups; outputs 228–232 are cumulative states 1–5 and the
retained `p61` is state 6.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p61"
REQUIRED_REVISION = "o9BReVvpuX9iUg"
OUTPUTS = tuple(range(228, 233))
CLONE_PREFIX = "r186o"
ELEMENT_IDS = tuple(f"p61_i{i}" for i in range(1849, 1896))

# Playback order is build_chunk_order. Bullet markers travel with their
# paragraph; the six Keynote chunks all target drawable 1720160.
CHUNKS = {
    1: ("1718091", ("p61_i1851", "p61_i1852", "p61_i1853")),
    2: ("1719963", ("p61_i1854", "p61_i1855")),
    3: ("1720573", ("p61_i1856", "p61_i1857")),
    4: ("1718811", ("p61_i1858", "p61_i1859")),
    5: ("1718727", ("p61_i1860", "p61_i1861")),
    6: ("1720694", ("p61_i1862", "p61_i1864")),
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p61_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for state, output in enumerate(OUTPUTS, start=1):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [element for chunk in range(state + 1, 7) for element in CHUNKS[chunk][1]]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p61_')}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 227 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
