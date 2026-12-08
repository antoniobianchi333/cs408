#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 187.

Fall structural-coverage page 33 / Keynote order 37 has nine ordered
By Paragraph chunks in one editable text drawable plus an All-at-Once graphic
event. The existing native slide keeps the complete final state; nine clones
precede it for the graphic-only state and cumulative paragraph reveals 1–8.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p62"
REQUIRED_REVISION = "rrvEGrp4esY6_g"
OUTPUTS = tuple(range(234, 243))
CLONE_PREFIX = "r187o"
ELEMENT_IDS = tuple(f"p62_i{i}" for i in range(1896, 1954))

# Playback order is the source build sequence. The separate All-at-Once
# drawable (1717839) is visible from state 1; these nine groups reveal the
# editable text paragraphs in order. Bullet markers travel with their text.
CHUNKS = {
    1: ("1719249", ("p62_i1898", "p62_i1899", "p62_i1900")),
    2: ("1718400", ("p62_i1901", "p62_i1902", "p62_i1916")),
    3: ("1718359", ("p62_i1903", "p62_i1904")),
    4: ("1718388", ("p62_i1905", "p62_i1906")),
    5: ("1719024", ("p62_i1907", "p62_i1908")),
    6: ("1719735", ("p62_i1909", "p62_i1910")),
    7: ("1720932", ("p62_i1911", "p62_i1912")),
    8: ("1718813", ("p62_i1913", "p62_i1914")),
    9: ("1718669", ("p62_i1915", "p62_i1918")),
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p62_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for offset, output in enumerate(OUTPUTS):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [element for chunk in range(offset + 1, 10) for element in CHUNKS[chunk][1]]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p62_')}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 233 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
